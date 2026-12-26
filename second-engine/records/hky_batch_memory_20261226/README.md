# Sizing the batched isotypic engine on `m = 4, k = 5, D = 13`

Date 2026-12-26. Host: shared 4 vCPU container. Engine
`second-engine/engine/src/cryptanalysis/hky_fp_tower_symm.rs` at the merge of
PR #721 and PR #720; driver
`experiments/msum-growth/rust/src/bin/msum_sym_repro.rs`.

The batched parallel loop holds a whole batch's rows in flight on top of the
stored echelons. On `m = 3, k = 5, D = 7` that costs 137-139 MB against the
serial loop's 88 MB. The cell where it could matter is `m = 4, k = 5, D = 13`,
the four-summand target, against a 256 GB ceiling (32 vCPU is the largest CPU
flavour available, and it caps at 256 GB).

**This is a projection, not a measurement.** The target cell was not run. What
was measured is four smaller cells and the target cell's column structure; the
rest is extrapolation, and §5 says how far it can be wrong.

## 1. What was added to measure it

* `symm_space_census(ring, c, t, m) -> SymmSpaceCensus`, and `--space-only on`:
  build a cell's space and report `cols`, `block_cols`, `d_λ` and the columns
  of each block by degree, running **no closure**. `Space::build` is linear in
  the monomial count, so this answers for cells whose closure cannot be run.
  `the_space_census_agrees_with_a_run` pins it against real runs on four cells.
* `SymmClosure::copies_bytes_peak`, `formed_bytes_peak`, `pending_bytes_peak`:
  the coefficient payload the batched loop holds in flight, the largest any one
  batch reached. **`formed` is moved into the batch's rows and becomes
  `pending`**, so those two are the same bytes at different times and are never
  added together; the in-flight payload is `copies + formed`. Payload only: no
  `Vec` headers, no allocator slack, so each is a floor on the real cost.
  All three are asserted thread-independent alongside the existing counters.

## 2. The target cell's structure, measured

`--m 4 --k 5 --p 2013265921 --seed 0 --D 13 --engine symm --space-only on`,
14.0 s, peak RSS 310 MB:

```
cols = 988,116
names      = [(4), (3,1), (2,2), (2,1,1), (1,1,1,1)]
d_λ        = [1, 3, 2, 3, 1]
block_cols = [48923, 130757, 82271, 116060, 34200]   sum 412,211
```

`Σ d_λ · block_cols = 988,116`, as it must.

## 3. The three terms of the budget

### 3.1 The space: 0.31 GB, measured

The `--space-only` peak above. It is paid once and does not depend on `batch`.

### 3.2 The echelon: `Σ_b 2 n_b²` bytes if the closure saturates

A stored row of block `b` with lead `ℓ` occupies `n_b − ℓ` words of 4 bytes.
If the closure saturates, every lead occurs once and the block costs
`4 · n_b²/2 = 2 n_b²`. Checked against every cell that was run:

| cell | saturated | `Σ 2n²` | measured `row_bytes`, hybrid | ratio |
|:--|:--|--:|--:|--:|
| `m 3 k 5 D 7` | yes | 89.7 MB | 79.8 MB | 0.89 |
| `m 3 k 6 D 7` | **no** | 1324.6 MB | 357.1 MB | 0.27 |
| `m 4 k 3 D 13` | yes | 1.5 MB | 1.5 MB | 1.00 |
| `m 4 k 4 D 13` | yes | 364.3 MB | 364.2 MB | 1.00 |

Two things this shows. The model is exact on a saturated cell and a large
over-estimate on one that does not saturate, so **it is an upper bound**. And
the hybrid store saves nothing on either four-summand cell — both have no row
below half density, so hybrid picks dense for every row. The 0.68-0.89
hybrid/dense savings seen at `m = 3` should not be assumed at `m = 4`.

For the target, saturated: **81.8 GB**, split
`4.79 / 34.19 / 13.54 / 26.94 / 2.34` GB over the five blocks.

### 3.3 The batch: measured in flight, then scaled

Peak RSS minus the echelon minus the space, against the measured in-flight
payload, at `--threads 4 --skip off --store hybrid`:

| cell | products / item | payload per product ÷ `8·Σ block_cols` | RSS ÷ payload |
|:--|--:|--:|--:|
| `m 3 k 5 D 7` | 7.49 | 0.78 | 1.50 |
| `m 3 k 6 D 7` | 8.98 | **0.12** | 2.24 |
| `m 4 k 3 D 13` | 7.05 | 1.36 | 1.69 |
| `m 4 k 4 D 13`, batch 64 | 9.55 | 1.20 | 0.95 |
| `m 4 k 4 D 13`, batch 256 | 9.55 | 1.13 | 1.22 |

The middle column exceeds 1 because a product projects into several targets
per block, not because a row is more than dense. `m 3 k 6 D 7` is an order of
magnitude below the rest: it is the one cell that does not saturate, its
products land in a thin degree band, and its projections are nearly empty.
**That cell is why this section is a band and not a number.** The two
four-summand cells, which are the target's shape, agree closely: 1.36, 1.20 and
1.13, with 7.05 and 9.55 products per item.

`m 4 k 4 D 13` was run at two batch sizes as a held-out check of the band
before it was applied to the target. Its payload per item is 2.51 MB at
batch 64 and 2.36 MB at batch 256 — flat, as the model assumes — and its
RSS/payload factors, 0.95 and 1.22, both fall inside the 0.95 to 1.69 band
taken from the other cells. Peak RSS 538 MB and 1122 MB; `row_bytes`
364.23 MB both times, so raising the batch sixteenfold moved the stored
echelon by 912 bytes and the peak by 584 MB.

## 4. The projection

Taking the four-summand cells for every constant — hybrid = dense,
products/item 7.05 to 9.55, payload factor 1.10 to 1.20, RSS/payload 0.95 to
1.69 — on an echelon of 81.8 GB and a space of 0.31 GB:

| `--batch` | batch working set | total peak |
|--:|:--|:--|
| 16 | 0.4 - 1.0 GB | 82.5 - 83.1 GB |
| 64 (default) | 1.6 - 4.1 GB | **83.7 - 86.2 GB** |
| 256 | 6.2 - 16.4 GB | 88.3 - 98.5 GB |
| 1024 | 24.9 - 65.4 GB | 107.0 - 147.5 GB |
| 2048 | 49.8 - 130.8 GB | 131.9 - 212.9 GB |
| 4096 | 99.5 - 261.6 GB | 181.6 - 343.7 GB — **over** |

**The batch is not the binding constraint.** At the default `batch 64` it adds
2 to 5 per cent to a budget the echelon already dominates, and the whole run
is projected at 84 to 86 GB against a 256 GB ceiling. The batch would have to
be raised past 2048, thirty-two times the default, before it threatened the
ceiling; there is no reason to go near that, since the measured wall-clock
gains flatten by `batch 64` and the round scheme's re-queue count grows
steeply beyond it (`m 4 k 3 D 13`: 196,157 requeues at batch 64,
1,213,347 at batch 1024).

Both directions of error are known. The echelon term is an upper bound: if the
target does not saturate it is smaller, as `m 3 k 6 D 7` was by 3.7x. The
batch term's floor assumes the thin regime does not apply at `m = 4`, which
the two four-summand cells support but do not prove.

## 5. What this projection does not establish

1. **It is not a run.** No four-summand cell beyond `k = 4` has been executed.
   The projection bounds what to expect; it does not show the cell fits.
2. **The extrapolation is three orders of magnitude** in the echelon term
   (364 MB measured to 81.8 GB projected) and the constants were fitted at
   peaks under 1 GB. An allocator that fragments differently at 80 GB, or a
   kernel that charges huge pages differently, is not captured. Nothing here
   was measured above 726 MB of peak RSS.
3. **`--verify on` is excluded.** The closedness check is serial, untouched
   and already infeasible at 19,958 rows; at 412,211 it is out of reach
   without a parallel `verify_closed`. Any run of this cell will be
   `--verify off`, which means its closedness is not independently checked.
4. **Only `--store` and `--batch` were swept**, at `--skip off`. The skip
   changes `products` and so moves the batch term, by at most the measured
   skip fractions (12 per cent at `m 3 k 5`, far less elsewhere), which is
   inside the band above.
5. **Claim ceiling: `toy`.** Four cells, the largest with 65,399 columns, on
   one shared 4 vCPU container. This supports a provisioning decision and
   nothing about the mathematics.

## 6. The thing that actually binds, and it is not memory

`m 4 k 4 D 13` (65,399 columns, 27,393 stored rows) took **1000.5 s** at
`--batch 64 --threads 4`. `m 4 k 3 D 13` (4,096 columns, 1,744 rows) took
about 1 s. Those two points give an exponent of 2.51 in the stored-row count,
and extrapolating to the target's 412,211 rows gives roughly 9·10⁵ s, about
**10 days on 4 vCPU**.

This is two points. No confidence interval can be drawn from two points, the
exponent is not derived from the algorithm, and a 32 vCPU host would cut it by
something between 4x and 8x on the measured thread scaling. It is recorded
because it is the first evidence of its kind for this cell and it points the
opposite way to the question that was asked: **memory looks comfortable and
time does not.** Sizing the runtime properly needs at least a third saturated
four-summand cell, and that is separate work.
