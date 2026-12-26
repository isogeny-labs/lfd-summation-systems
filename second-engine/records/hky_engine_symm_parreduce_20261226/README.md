# Parallel echelon reduction in the `S_m` isotypic engine

Date 2026-12-26. Host: shared 4 vCPU container. Engine
`second-engine/engine/src/cryptanalysis/hky_fp_tower_symm.rs`; driver
`experiments/msum-growth/rust/src/bin/msum_sym_repro.rs`. Base of the
comparison is `c33f7df8` (the skip + block-level parallelism branch,
PR #721).

Owner authorisation, 2026-12-26: "yes relax the muladds constraint and
parallelize the reduction". Until then the parallelism in this engine was
required to leave `muladds` bit-identical, which confines it to the stages
that read no mutable echelon. That bar is lifted here, and only for the cost
counters.

## 1. What was added

`SymmOptions::par_reduce` (**default on**), after `par_second` of
`hky_fp_tower_fast2`. With it off, a block's batch is one serial
reduce-and-insert chain, byte-for-byte the pre-2026-12-26 path. With it on, a
block's batch is driven in deterministic rounds:

1. every pending candidate is reduced against the block's echelon **frozen as
   it stands**, in parallel (`Ech::reduce` takes `&self` and a private dense
   accumulator, so the phase is a pure map over immutable state);
2. serially, in the candidates' fixed order, a candidate whose leading column
   is still free is inserted;
3. the rest go to the next round.

A rejected candidate is carried forward **as the round reduced it**
(`Cand::Reduced(lead, data)`: monic, dense from its lead, zero below), not as
it arrived, so the next round resumes at `lead` rather than redoing the
elimination below it. No arithmetic is thrown away. The literal
restart-from-the-original scheme was implemented first and measured: on
`m=4, k=3, D=13` it took `muladds` from 1,248,207,726 to 10,785,123,921
(8.6x, 88% discarded) and made the cell slower. It is not what is shipped.

New counters: `SymmClosure::rounds`, `requeued`, `requeue_muladds`. New
driver flag `--parreduce on|off`.

## 2. Why the space does not move

Every candidate is either reduced to zero (already in the span) or inserted,
having only been scaled and had multiples of echelon rows subtracted. After
the batch the echelon therefore spans exactly `span(before) + span(batch
rows)`, which is what the serial chain spans. The set of leading columns of an
echelon basis is an invariant of the space, so the pivots, their degrees, the
per-block ranks, `contains_one` and `inserted` are the serial chain's.

What *can* differ is the entries of a stored row **above** its lead: accepting
two candidates in one round leaves each unreduced against the other, which a
non-interreduced echelon (`Ech::insert` only pushes) allows. Those differences
reach the cost counters, because later products are formed from stored rows.

## 3. The three certified cells (`--p 2013265921 --seed 0 --engine symm`)

Re-run independently of the implementing author, `--threads 1` and
`--threads 4`, `--skip off` and `--skip on`. Every run reproduced the
certified values exactly:

| cell | profile | rank | one | block_rank |
|---|---|---|---|---|
| `m=3 k=5 D=7` | `[1, 16, 121, 576, 1941, 4944, 9949, 16384]` | 16384 | true | `[2992, 5456, 2480]` |
| `m=3 k=6 D=7` | `[0, 0, 0, 0, 0, 3, 2375, 19958]` | 19958 | false | `[3635, 6649, 3025]` |
| `m=4 k=3 D=13` | `[1, 13, 79, 299, 794, 1586, 2510, 3302, 3797, 4017, 4083, 4095, 4096, 4096]` | 4096 | true | `[330, 630, 336, 378, 70]` |

Naive control, `--engine symmnaive --m 4 --k 3 --D 13`: `rank=330`,
`block_rank=[330, 0, 0, 0, 0]`, unaffected by `--skip on`. It collapses, as it
must.

**Thread-independence holds in full.** At 1 and 4 threads every counter
(`products`, `inserted`, `muladds`, `row_words`, `row_nnz`, `skipped_items`,
`covered_cols`, `rounds`, `requeued`, `requeue_muladds`) was identical, on all
three cells, with the skip off and on.

`--parreduce off` on the new binary reproduced the base binary at `c33f7df8`
exactly on `m=3 k=5 D=7` (`row_words=22393104`, `row_nnz=15527548`,
`products=49745`, `muladds=316476730066`). The old path is untouched.

## 4. What the scheme costs

Repeated work is small, because a rejected candidate resumes rather than
restarts. `muladds`, `--skip off`, `--threads 4`:

| cell | base `c33f7df8` | round scheme | delta |
|---|---|---|---|
| `m=3 k=5 D=7` | 316,476,730,066 | 317,222,365,060 | +0.24% |
| `m=3 k=6 D=7` | 187,592,706,301 | 191,642,933,476 | +2.16% |
| `m=4 k=3 D=13` | 1,248,207,726 | 1,248,207,726 | 0 |

`requeue_muladds` (the arithmetic in rounds after a block-batch's first) is
much larger (2.8% of total on `m=3 k=5`, 23.5% on `m=3 k=6`), but it is
*continuation*, not repetition; the honest cost is the total delta above.

## 5. Wall clock, interleaved against the base

Alternating base/new on the same shared container, `--threads 4 --verify off
--skip off`, every individual run:

| cell | base (s) | new (s) | ratio of medians |
|---|---|---|---|
| `m=3 k=5 D=7` | 65.9, 63.9, 63.4 | 23.2, 23.4, 23.1 | **2.75x** |
| `m=3 k=6 D=7` | 79.0, 74.8 | 25.7, 25.8 | **2.95x** |
| `m=4 k=3 D=13` | ~0.9 | ~0.9 | 1.0x (no gain) |

Peak RSS is flat: `m=3 k=5` 143-145 MB either way; `m=3 k=6` 551-557 MB base
against 562-566 MB new (+2%); `m=4 k=3` 20 -> 23 MB.

`m=4 k=3 D=13` gains nothing: it is a one-second cell whose batches are too
small for the rounds to pay, and its counters are identical, so what is left
is pure round overhead.

Thread scaling of the new engine on `m=3 k=5 D=7`, `--skip off`: 91.3 s at one
thread, 22.6 s at four (4.0x), with every counter identical.

## 6. What this narrows, and what was not done

* **Batch-independence of the cost counters is gone**, and cannot survive any
  round scheme: a wider batch puts more candidates in a round, so more of them
  collide. `m=4 k=3 D=13` at `--threads 4`: batch 1 gives `rounds 6942,
  requeued 1,457`; batch 64 gives `1882 / 196,157`; batch 1024 gives
  `1798 / 1,213,347`. Thread-independence is **not** affected.
  `symm_schedule_does_not_depend_on_the_thread_count` now asserts the full
  counter set at threads 1/2/4 *for each batch size separately*, and across
  batch sizes asserts the space (`dims`, `block_rank`, `contains_one`,
  `inserted`, and `inserted == sum(block_rank)`) for the round path plus the
  **entire** old set for the serial path. Nothing that still holds was
  dropped. All certified cells use the default `batch 64`.
* **The default changed.** `par_reduce` defaults to on, so cost counters
  recorded for this engine before 2026-12-26 are no longer reproduced by a
  bare invocation; `--parreduce off` reproduces them. Profile, rank, block
  decomposition and `contains_one` are unaffected.
* **The independent closedness check was not run to completion on
  `m=3 k=6 D=7`.** That is the only certified cell with `contains_one=false`,
  hence the only one where `verify_closed` actually executes
  (`verify_nonzero=0` elsewhere is vacuous). It was started on both binaries
  and killed with no output after 31 min (base) and 70 min (new).
  `verify_closed` is untouched, serial and simply very expensive at 19,958
  rows. **Infrastructure stop, not a finding: not attempted to completion, in
  either engine.** Closedness for the round path is covered by
  `par_reduce_keeps_the_space` (`verify: true`, `verify_nonzero == 0`) on four
  small cells with the skip off and on. Running it on `m=3 k=6` needs a budget
  in hours or a parallel `verify_closed`, which is separate work.
* No run at four summands beyond `k=3`, and no extrapolation to the
  `m=4, k=5, D=13` target cell.

## 7. Note added 2026-12-26 after the merge with PR #720

`origin/main` merged PR #720 into this branch the same day, bringing the
hybrid sparse/dense row store (`--store hybrid|dense|sparse`, default
**hybrid**). Every number in §3, §4 and §5 above was measured before that
store existed, i.e. with all rows dense, so they reproduce with `--store
dense` and not under today's default:

* §3's certified profiles, ranks, `contains_one` and `block_rank` are
  store-independent and were re-checked after the merge on all three cells
  with both stores at 1, 2 and 4 threads — exact, with every counter
  identical across thread counts.
* §4's `muladds` table reproduces **exactly** with `--store dense`:
  317,222,365,060 at `m 3 k 5 D 7`, 191,642,933,476 at `m 3 k 6 D 7`,
  1,248,207,726 at `m 4 k 3 D 13`, and the base column likewise with
  `--store dense --parreduce off`. With `--store hybrid` the same runs read
  268,031,757,566, 76,560,185,982 and 1,248,207,726 — the hybrid store does
  less arithmetic per elimination, so the deltas in §4 are specific to the
  dense store.
* §5's wall-clock comparison is between two binaries that both stored rows
  dense; it says nothing about the hybrid store and was not re-run.

#720 had briefly made `muladds` store-independent by counting non-zeros in
the dense branch; that was changed back in the reconciliation, which is why
§4 reproduces at all. See
`second-engine/records/hky_engine_symm_skip_20261226/README.md` §6.3. No
number above was edited.

## 8. Wall clock after the merge: this branch against `origin/main`

§5 compared two binaries that both stored rows dense and is not re-run here.
What follows is a different comparison, taken after the merge by a second
author: the merged branch (`f3ffb5a0`: hybrid store, batched parallel loop,
round scheme) against `origin/main` (`5060fecc`: hybrid store, serial loop,
no round scheme), both at their own defaults, `--store hybrid --skip off`,
the merged branch at `--threads 4`. Interleaved on the same shared 4 vCPU
container, every individual run:

| cell | `origin/main` (s) | merged branch (s) | ratio of medians |
|:--|--:|--:|--:|
| `m 3 k 5 D 7` | 190.8, 190.8 | 34.4, 33.9 | **5.6x** |
| `m 3 k 6 D 7` | 86.9, 88.7 | 23.4, 22.9 | **3.8x** |

Two things these numbers do **not** say.

* They are not a measurement of the round scheme alone. The merged branch
  differs from `origin/main` in the batched parallel loop, the round scheme
  and the restored dense `muladds` accounting at once; §5 is the isolated
  comparison, and it is dense-store only.
* The hybrid store is not uniformly faster than the dense one. At
  `m 3 k 5 D 7` the merged branch runs 34 s on `--store hybrid` against 23 s
  on `--store dense` at four threads, while storing 79.8 MB of rows against
  89.6 MB: the sparse scatter costs more per eliminated column than the dense
  `axpy` saves. At `m 3 k 6 D 7` it wins on both, 23 s against 26 s and
  357 MB against 525 MB. Which store is right is therefore a per-cell
  question, not a default to settle once.

Peak RSS, same runs: `m 3 k 5 D 7` 88 MB on `origin/main` against 137-139 MB
merged; `m 3 k 6 D 7` 415 MB against 431-432 MB. The batch is what costs it.
That gap is small here and is **not** extrapolated to the four-summand target
cell, where the ceiling binds; sizing it there is separate work and has not
been done.
