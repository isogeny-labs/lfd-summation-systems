# Parallelising the isotypic closure engine — what it buys, and its ceiling

> **Superseded in part, 2026-12-26.** The implementation this record
> measures — parallelism over blocks, one worker per irrep — is **not the
> engine in the tree**. PR #721 (`claude/msum-symm-skip-par-20261226`) was
> developed concurrently and unknown to this work, landed first, and goes
> further: it parallelises the product formation as well, which §3 below
> identifies as the sequential remainder, and adds the witness spaces,
> batching and `parreduce` that §5 lists as untouched. When PR #725 was
> merged on top of it with an administrator bypass, git auto-merged the two
> rewrites of the same loop into a file that did not parse, and `main` was
> briefly broken; the engine source was then restored to #721's.
>
> What still holds, and why it is kept:
>
> - **§7's `m4 k4 D13` closure is a fact about the cell**: it closes, with
>   the profile, rank, `block_cols` and `(dim)` identity exact against
>   `fast2` and the combinatorial census. The 3,680.8 s and 378 MB were
>   measured with the superseded engine, so treat them as an upper bound on
>   time for a four-summand closure, not as the current engine's figures.
> - **§7.1's correction is independent of either engine.** `fast2` was not
>   touched by #721 or #725; its clean 1,258.0 s against
>   `hky_engine_sym4_20261220/` §6.6's contended 3,303 s stands, and so does
>   the conclusion that the speed gap was understated.
> - **§1's failed premise stands as a warning** about the branching, whoever
>   writes the parallel schedule.
>
> §3's and §4's thread-scaling tables describe code no longer present and
> should not be quoted for the current engine. Re-measure against
> `hky_engine_symm_parreduce_20261226/`.


Date 2026-12-26. Engine `src/cryptanalysis/hky_fp_tower_symm.rs`
(`closure_symm`), option `SymmOptions::threads`. This is the lever
`records/hky_engine_sparse_skip_20261226/` §6 left first in the queue: the
engine was single-threaded throughout while the production split engine has
used rayon all along.

Every number here is `[pcc:unverified]` (an instrument note); no Otto decision
is issued from this record and it approves no upstream contract. The host is a
shared 4-vCPU container. Parallel timings are **noisier than the
single-threaded ones** — see §3, where the same configuration varied by 18 %
between two runs — so every ratio below is given as a range over repeats, not
as a single figure.

All runs `--p 2013265921 --seed 0`, driver
`experiments/msum-growth/rust/src/bin/msum_sym_repro.rs`, `--store hybrid`.

## 1. The first design was wrong, and an assert caught it

The plan was to run the targets of one `(copy, variable)` side by side on the
grounds that they name distinct irreps, so their echelons would be disjoint.
The justification offered was that `S_m ↓ S_{m−1}` is multiplicity-free.

That is true as a decomposition into irreps and **false as a count of stored
rows**, which is what the engine indexes by. An `H`-irrep `χ` of dimension
`d > 1` occupies `d` Gelfand-Tsetlin rows, every one of them tagged with the
shape `χ`. For `λ = (3,1)` of `S_4`, removing the box holding 4 leaves `(2,1)`,
which has two standard tableaux: **two targets of the same item, in the same
irrep**. A runtime assert on the claim failed on the first test run, at
`H`-type 1, irrep 1.

The premise was written as an assert rather than a comment precisely so that
being wrong about it would stop the engine instead of silently corrupting an
echelon under two concurrent writers. It did.

## 2. What is implemented

An item's targets are **grouped by irrep**. Each block's echelon is served by
exactly one worker, which walks that block's targets in their original order,
so every echelon evolves exactly as it does single-threaded. The per-target
results are merged back in target order, so the queue is built in the same
order too.

Parallelism is therefore over **blocks**, and its degree is the number of
irreps: **3 at `m = 3`, 5 at `m = 4`**. `threads = 1` is the default and is
the engine as it was; `0` takes rayon's default pool, `n > 1` builds a pool of
`n`.

Because nothing is reordered, the parallel run is not merely equivalent to the
sequential one but **identical**, and that is what is checked:
`threads_change_nothing` requires 2 and 4 threads to agree with 1 on the
profile, the per-block ranks, and the `muladds`, `products`, `inserted`,
`row_bytes` and `skipped_items` counts, with the skip both on and off. The
counters are the sharp part — an equivalent closure reached by a different
route would still match the profile.

## 3. `m3 k6 D7`, the proper closure (3 irreps)

`N = 63,004`, rank 19,958, `1 ∉ V`. Two independent repeats of the batch:

| threads | run A | run B | peak RSS |
|--:|--:|--:|--:|
| 1 | 102.6 s | 107.9 s | 419 MB |
| **3** | **67.7 s** | **79.8 s** | 405 MB |
| 4 | 77.8 s | — | 405 MB |

Every run reports `profile = [0,0,0,0,0,3,2375,19958]`, `rank = 19958`,
`contains_one = false`, `block_rank = [3635,6649,3025]`,
`row_bytes = 352,087,752` and `muladds = 45,461,646,972` — identical across
thread counts, as §2 requires.

- **Speedup `×1.35` to `×1.52`** (wall `×0.74` to `×0.66`). The spread is the
  host: the single-threaded cell repeated within 5 %, the 3-thread cell within
  18 %.
- **Four threads is slower than three** (77.8 s against 67.7 s in the same
  batch). There are only three irreps at `m = 3`, so the fourth worker has no
  block to serve and adds contention on a 4-vCPU host. Thread count above the
  irrep count is not free.
- Peak RSS fell slightly rather than rising: the per-block scratch replaced a
  shared one of the same width, so it costs `nblk × widest × 8 B` — 1.0 MB
  here, and a projected 5.2 MB at `m4 k5 D13`. Not a factor.

**The ceiling.** Amdahl against the measured speedups puts the parallelised
region at **39 %–51 %** of the run, so even with unlimited workers this change
tops out between `×1.6` and `×2.0` on this cell. The rest is the product
scatter and `bucketise`, which run once per `(copy, variable)` and are still
sequential. Going past that ceiling means parallelising the scatter across
variables, which needs a `Buf` per thread (`nmono` accumulators each: 9 MB a
thread at `m4 k5 D13`) and is **not** attempted here.

## 4. `m4 k3 D13` — parallelism costs on a small cell

`N = 4,096`, saturated, `1 ∈ V`:

| threads | wall |
|--:|--:|
| 1 | 2.7 s |
| 4 | 3.6 s |
| 5 | 3.5 s |

**`×1.3` slower.** The cell has 12,288 products, so the pool is entered 12,288
times for reductions against echelons at most 630 columns wide; the scheduling
costs more than the work saves. Output is identical (`muladds = 1,248,207,726`
throughout), so this is a cost, not a fault.

No threshold is wired in to switch the parallel path off below some size:
there are two cells of evidence here, which is not enough to place one.
`threads = 1` stays the default, and a caller who knows the cell is small
should leave it there.

## 5. Scope

This changes no arithmetic: `muladds` is identical at every thread count, as
it was across the row stores in the previous record. It is a scheduling
change, and it buys `×1.35`–`×1.52` on one proper closure with a hard ceiling
near `×2`. It does not close `m4 k5 D13`, raise any bound, or alter the
memory position of `hky_engine_sparse_skip_20261226/` §5, which declined to
offer a figure for that cell.

The levers still untouched are `fp_gemm` batching, epochs, interreduction, the
sweep, the witness spaces, and the per-variable scatter named in §3.

## 6. How to reproduce

```sh
cd second-engine/engine && cargo test --release          # 40 tests
cd experiments/msum-growth/rust && cargo build --release
./target/release/msum_sym_repro --m 3 --k 6 --p 2013265921 --seed 0 --D 7 \
    --engine symm --threads 3
```

`--threads N` (1 = sequential, 0 = rayon default). Note that `/usr/bin/time`
is not installed in this container; the driver prints its own wall time and
peak RSS.

## 7. `m4 k4 D13` closes — and a correction that reverses its headline

`records/hky_engine_sym4_20261220/` §6.6 recorded this cell as **killed at a
5,400 s cap, incomplete**, with the isotypic engine single-threaded. It now
closes. It is the first four-summand cell beyond the trivial `m4 k3 D13` this
engine has ever closed.

| engine | threads | wall | peak RSS |
|:--|--:|--:|--:|
| `symm` | 4 | **3,680.8 s** | **378 MB** |
| `fast2` split (rayon) | 4 | **1,258.0 s** | 2,718 MB |

Both runs had the host to themselves, one after the other.

The closure agrees with the definitional engine on every independent check:

- `profile = [1, 17, 137, 697, 2517, 6885, 14893, 26333, 39203, 50643, 58651,
  63019, 64839, 65399]`, which is digit for digit the profile §6.6 recorded
  for `fast2`, and the one `fast2` reproduced here;
- `rank = 65,399`, `contains_one = true`;
- `block_cols = block_rank = [3855, 9154, 5430, 7134, 1820]`, exactly the
  `m4 k4 D13` row of the exact census in `hky_engine_sym4_20261220/` §2, which
  was computed combinatorially and never from a run;
- the `(dim)` identity: `3855 + 3·9154 + 2·5430 + 3·7134 + 1820 = 65,399`.

### 7.1 The correction

**§6.6's `fast2` figure of 3,303 s is inflated by contention.** That record
says plainly that its two engines shared the host — "`symm` ran about half the
run alongside `fast2`" — and warns its time column is not a fair comparison.
Measured alone, `fast2` closes this cell in **1,258.0 s**: §6.6 overstates it
by **2.63×**.

So the honest comparison is not the favourable one. With four threads the
isotypic engine is **2.93× slower** than the production engine on this cell,
at **0.139×** its peak memory. §6.6's conclusion — that compute, not memory,
is the binding constraint — is not softened by this round. It is **confirmed,
and was understated**: the real speed gap at `m4 k4 D13` is wider than the
contended numbers suggested, and parallelism has already been spent.

Anyone quoting a speed comparison from §6.6 should use 1,258.0 s instead.

### 7.2 What the memory number is worth

The `378 MB` is the first **measured** four-summand memory figure for this
engine; everything before it was a projection from the `Σ col² · 4 B` model
that `hky_engine_sparse_skip_20261226/` §5 showed to be loose by 5.0× where it
could be checked.

Two things it does not settle. The cell is **saturated** (`1 ∈ V`): its rows
are 96 % dense (`row_nnz/row_words = 0.961`) and only **49 of 27,393** were
stored sparse, so the hybrid store of the previous round contributes almost
nothing here and the measured ratio is the isotypic representation's alone. A
proper closure at four summands may behave differently in both directions.

And applying the measured `0.139` to the production engine's projected 505 GB
for `m4 k5 D13` gives about **70 GB** — against §6.5's model-based 164 GB, and
under the 256 GB ceiling. That is a **one-point extrapolation across a change
of `k`**, from a saturated cell to one that may not be, and it is recorded as
an extrapolation, not a projection to plan on. The memory case for the
four-summand target cell now has a measurement behind it for the first time;
the compute case is worse than it looked.
