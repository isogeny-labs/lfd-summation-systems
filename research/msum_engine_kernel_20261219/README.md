# msum closure engine: kernel and blocking pass (2026-12-19)

Branch `claude/msum-engine-kernel-20261219`. Engine
`second-engine/engine/src/cryptanalysis/{hky_fp_tower_fast.rs,hky_fp_tower_fast2.rs}`,
driver `experiments/msum-growth/rust` (`msum_direct`). Every change keeps
the closure bit-for-bit: the same reductions in the same order, the same
stored rows, the same `muladds`, `rows_reduced`, `entries`, `zero` and
`reducers` counters (checked by the engine's equality tests and on both
cells below). Only the time changes. `[pcc:unverified]` applies to every
statement here: these are instrument measurements on one 4-vCPU VM, not a
lab fact.

## Where the time goes (k = 6 cell, before this pass)

`--m 3 --k 6 --p 2013265921 --seed 0 --D 7 --verify on --sym on`,
4 threads, quiet host, 163.4 s wall:

| phase | s | share | notes |
|:--|--:|--:|:--|
| `verify_closed` (exact closedness check) | 100.7 | 62 % | 71,251 products, 2.40e11 muladds, 7.3e7 reducer rows: sparse rows, scalar, no sweep, one product at a time |
| parallel section (form + reduce) | 56.7 | 35 % | 1.40e11 muladds; phase 0 (sweep) 1.09e11 of them; 6.5e10 on products that reduce to 0 |
| interreduction (16) | 4.2 | 3 % | 1.9e10 muladds |
| second pass + insertion | 1.5 | 1 % | |

(`parallel_s` was 45.6 s in another quiet run: the VM's memory bandwidth
varies by ±15 % between runs with nothing else running; every A/B below
is interleaved for that reason.)

Work actually done by the reductions of the main loop at k = 6 (new
counters `dense_words`, `sparse_terms`): 1.34e11 words through the SIMD
kernel (zeros of dense tails included) and **9.9e10 terms through the
scalar sparse-row path** (43 % of the applied terms; 7 % at k = 5).
From the 3-thread times, the sparse path costs about 2.6 cycles per
term against about 0.5 cycle per word for the dense kernel, so at k = 6
it takes roughly three quarters of the reduction time. The density
threshold `dense_num/dense_den = 1/3` is above the compute break-even
(~1/5); lowering it trades memory (4 bytes per word against 8 per term)
for time and changes no result (`--dense-den` in the driver; measured
only under contention here, see below).

`perf` (cpu-clock sampling; the VM exposes no hardware counters), k = 5:
`axpy_avx512` 47 %, the sweep's tile closure (sparse scalar path) 12 %,
`Echelon::apply` 10 %, `scan` 4 %, `Space::multiply` + its sort 5 %.
k = 6 (new engine, `--verify random`, partly contended): the sweep's tile
closure 49 % (its inline scalar sparse loop), `axpy_avx512` 17 %,
`Echelon::apply` 12 %, `cascade_tiled` 4 % (its (D) sparse loop),
`Space::multiply` 3 %: about two thirds of the time is scalar sparse-row
work, the dense kernel a sixth.

Density threshold, k = 6, `--verify random`, interleaved pairs under
the same steady one-thread background load (so absolute times are high):
`--dense-den 3` (default) 69.5 / 68.8 s, `--dense-den 8` 67.1 / 66.8 s;
sweep 40.4 → 36.8 s, interreduction 5.3 → 6.7 s; sparse terms
9.9e10 → 1.2e10, dense words 1.34e11 → 5.08e11, stored words
2.07e8 → 3.04e8 (+47 %, RSS 2.3 → 2.6 GB). Same counters, same rows.
About 3.5 % of wall for half again the memory: the default stays 1/3.

## What changed

1. **Explicit AVX-512 / AVX2 `axpy`** (`hky_fp_tower_fast.rs`). The
   auto-vectorised loop already used zmm, 4× unrolled, but multiplied
   64 × 64 (`vpmullq`, 3 µops) and selected with `vpmovq2m` + masked move.
   Both factors are below 2³¹, so `vpmuludq` is exact, and the lazy
   reduction is one `vpminuq` (`t < 2⁶³`). Same accumulator words, bit for
   bit (test `simd_kernels_are_bit_identical_to_the_portable_one`: every
   length 0..100, unaligned starts, extreme inputs). Microbenchmark,
   1 thread: 0.26 → 0.13 ns per word L1/L2-resident, no change once the
   working set leaves L2 (≈0.45 ns per word): the kernel was not the
   limiter, memory is.
2. **Tiled batch cascade** (`cascade_tiled`, option `tiled_cascade`,
   default on). After the swept phase 0, the cascade against the rows
   inserted since the epoch ran per product over its whole accumulator
   (the rows streamed once per product). It now runs for the batch by
   tiles of epoch columns: (D) pairs determined in earlier tiles are
   applied to the tile, rows outer, users inner (one task per contiguous
   chunk of products); (C) each product scans its tile and records the
   rows it hits. Same pairs in the same column order; the accumulator
   words are canonical residues below p² after every lazy add, so the
   order of additions to an entry does not change them.
3. **Next-row prefetch** in the sweep and in (D): the tile is bound by the
   first read of each short row segment (hardware prefetch restarts per
   segment); the next segment is prefetched into L2 while the current
   row's users are served. Sweep-tile emulation, 1 thread: +15–40 %;
   in the k = 5 cell the sweep phase went 4.66 → 4.14 s and 4.16 → 3.86 s
   (contended pairs).
4. **Blocked interreduction** (`reduce_tails_tiled`, option
   `tiled_interreduce`, default **off**): a block's tails reduced together
   by the tiled cascade against the same pre-block echelon. Same rows and
   counts, but slower here (k = 6: 6.2 → 8.8 s, k = 5: 3.4 → 5.8 s,
   contended) because the per-row path's bitmap skips the zeros these
   sparse tails leave while the tiled scan visits every column. Kept as
   an option for a host where the rows stream from DRAM.
5. **Closedness check** (`verify_closed`): the full-column copy is
   back-substituted (same span `W`), put in a non-pivot epoch with the
   usual storage forms, and the check products are reduced in batches by
   the sweep. 14 % more muladds (fuller rows: 2.73e11 against 2.40e11),
   SIMD and row sharing instead of sparse scalar rows: 98.5 → 82.0 s at
   3 threads. New counters `verify_muladds`, `verify_reducers`.
6. **Randomised closedness check** (`verify_random: r`, driver
   `--verify random[:r]`, default exact): per part, `r` random
   combinations `h = Σ λ_g g` of the rows of degree below `c` (fixed
   xorshift stream), every `x_v · h` reduced; by linearity a false pass
   has probability at most `n_v · p^{-r}` per part (≤ 1.5e-8 for r = 1,
   ≤ 1e-17 for r = 2 at this p); a failure is certain; the generators
   stay exact. 2.5e10 muladds and 5–8 s instead of 2.7e11 and 65–100 s.
   Test: it passes on a correct closure and sees fault 1.
7. Counters and timers: `form_s`, `sweep_s`, `cascade_s` (split of
   `parallel_s`), `dense_words`, `sparse_terms`; the driver records the
   `Fast2Stats` Debug output in `closure.stats_debug` and takes
   `--dense-den N`, `--tile-kb N` (tuning that changes no result).

## Measurements

Host: 4 vCPU Intel Xeon @ 2.1 GHz (AVX-512, 2 MB L2 per core, 260 MB L3),
16 GB. Other agents ran benchmarks on the same VM during most of this
work; "clean" means no other `msum_direct` process before and after the
run. The cells are specified at 4 threads; the only fully clean
interleaved A/B was taken at 3 threads (`RAYON_NUM_THREADS=3`; the
schedule and all counters do not depend on the thread count).

Clean interleaved A/B, 3 threads, exact check, base → new:

| cell | wall s | closure part s (par + 2nd + IR) | verify s |
|:--|--:|--:|--:|
| k = 5 (run 1) | 12.0 → 11.3 | 12.0 → 11.3 (no check: 1 ∈ V₇) | – |
| k = 5 (run 2) | 12.0 → 11.2 | 12.0 → 11.2 | – |
| k = 6 exact | 157.4 → 137.8 | 58.6 → 55.5 | 98.5 → 82.0 |
| k = 6 `--verify random` (new only) | 62.4 | 55.3 | 6.7 |

Clean single runs, 4 threads: base k = 6 exact 164.2 s, 163.4 s and
139.7 s (three runs: the VM drifts); new k = 6 exact 112.6 s
(par 42.4, IR 4.0, verify 64.6); new k = 6 `--verify random` 53.8 s
(verify 5.3). k = 5: base 12.0 / 12.1 s, new 11.3 / 11.2 s (one other
single-thread process alive during these four). The k = 5 cell runs no
faster on 4 threads than on 3: the shared memory bandwidth is the bound.

Rates (new, 4 threads, k = 6): closure 1.60e11 counted muladds in
47.7 s = 3.3e9 per second (2.3e11 applied words/terms: 4.9e9 per
second); the sweep alone 1.09e11 counted in 31.7 s.

Reproduction with the changed engine (both cells, exact check):

```
k = 5: profile [1, 16, 121, 576, 1941, 4944, 9949, 16384], contains_one, muladds 61671676073
k = 6: profile [0, 0, 0, 0, 0, 3, 2375, 19958], closed, verify_products 71251, verify_nonzero 0, muladds 159825612464
```

identical to the baseline engine's counters (both profiles, `muladds`,
`rows_reduced`, `entries`, `peak_words`).

## Not done / open

- The sparse scalar path is the dominant cost at k = 6 and is near its
  natural cost per term (about one L2 access per term); the density
  threshold buys little (above); a sparse format with 16-bit column
  deltas would halve its bytes but not its accesses.
- The sweep's row stream (each stored row read once per batch) is the
  DRAM bound on the 32-core host (estimate: 2.8e10 muladds/s × ~3.3
  bytes per muladd ≈ 90 GB/s); fewer, larger batches would cut it but
  change the schedule, so this pass did not touch `batch_max`.
- `cascade_tiled` allocates one `u32` per echelon row per thread chunk
  per batch (51 MB per batch at 400k rows × 32 threads): small against
  a batch there, but a reusable scratch would be cleaner.
- `tiled_interreduce` should be re-measured where the rows stream from
  DRAM.
