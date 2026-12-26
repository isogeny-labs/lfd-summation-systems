# The lead-cover skip in the `S_m` isotypic engine: what it cost and what it bought

Date 2026-12-26. Host: 4 vCPU, single-threaded runs (this engine has no
parallelism; a sibling branch adds it). Engine
`second-engine/engine/src/cryptanalysis/hky_fp_tower_symm.rs`; driver
`experiments/msum-growth/rust/src/bin/msum_sym_repro.rs`.

`PROOF.md` next to this file is the adaptation of
`records/hky_engine_skip_20261118/PROOF.md` to this engine, and says which of
its steps were checked here and which were not. This file is the measurement.

## 1. What was added

* `SymmOptions::skip` (**default off**), `skip_order` (κ), `skip_witness`,
  `skip_fault` (negative controls 6, 7, 8), mirroring `Fast2Options`.
* `SymmClosure::skip_on`, `queued_items`, `skipped_items`, `covered_cols`,
  `witness_products`, `witness_ms`.
* Driver flags `--skip on|off --skip-order 0|1 --skip-witness 0|1
  --skip-fault 0|6|7|8` (`--engine symm` only).

The decision is taken once per (stored row × block-0 variable), **before the
row is lifted** to its `d_λ` copies, which is both what the `sym4` audit asked
for and what `PROOF.md` case 2 requires (a variable must be formed for every
copy of a row or for none). When every variable of a row is covered, the lift
itself is skipped.

## 2. The three certified cells, skip off against skip on

All at `--p 2013265921 --seed 0`, `--engine symm`. Profile, rank, block
columns, block ranks, `contains_one` and `inserted` are **identical** in every
pair; only the cost counters and the stored row words move.

| cell | skip | products | muladds | items queued | skipped | wall (s) |
|:--|:--|--:|--:|--:|--:|--:|
| `m 3 k 5 D 7` | off | 49,745 | 316,476,730,066 | 33,190 | 0 | 134.1 |
| `m 3 k 5 D 7` | on  | 42,140 | 277,901,422,424 | 33,190 | 5,628 (17.0%) | 113.4 |
| `m 3 k 6 D 7` | off | 14,250 | 187,592,706,301 | 9,522 | 0 | 121.4 |
| `m 3 k 6 D 7` | on  | 14,127 | 187,111,771,589 | 9,522 | 82 (0.86%) | 121.2 |
| `m 4 k 3 D 13` | off | 12,288 | 1,248,207,726 | 5,232 | 0 | 3.0 |
| `m 4 k 3 D 13` | on  | 11,176 | 1,180,008,005 | 5,232 | 472 (9.0%) | 3.3 |

Reproduced with the skip **off**, against the recorded reference:
`m 3 k 5 D 7` profile `1 16 121 576 1941 4944 9949 16384`, rank 16384,
`contains_one` true, blocks `2992, 5456, 2480`, products 49,745,
inserted 10,928, muladds 316,476,730,066, peak RSS 95 MB — all exact.
`m 4 k 3 D 13` profile `1 13 79 299 794 1586 2510 3302 3797 4017 4083 4095
4096 4096`, rank 4096, blocks `330, 630, 336, 378, 70`, products 12,288,
muladds 1.248e9 — all exact.

`m 3 k 6 D 7` reproduces too: profile `0 0 0 0 0 3 2375 19958`, rank 19,958,
`contains_one` false, blocks `3635, 6649, 3025`, with the skip off and on.

Multiply-adds saved: **12.2%** at `m 3 k 5 D 7`, **5.5%** at `m 4 k 3 D 13`,
**0.26%** at `m 3 k 6 D 7`.

The spread is structural, not noise. A cover at a degree-`d` column is minted
by a product of a degree-`(d − 1)` row, and `PROOF.md` needs `d ≤ c − 1`, so
only rows of degree `≤ c − 2` can cover anything. At `m 3 k 6 D 7` the whole
closure sits at degrees 5 to 7 with `c = 7`: exactly three rows have degree
`≤ 5`, so there is almost nothing to cover with and the criterion is inert
(82 of 9,522 items). At `m 3 k 5 D 7` the closure is populated from degree 0
up, and 17% of the items go. A cell's saving is therefore governed by how
much of its closure sits two or more degrees below the truncation; that is a
property of the instance, and it is not predictable from these three points.

Negative control: `--engine symmnaive` at `m 4 k 3 D 13` still collapses to
rank **330** (block ranks `330, 0, 0, 0, 0`), not 4096.

## 3. The witness pass is what makes the criterion bite — and it is not free

`sym4` README §7.2–7.3 proposed starting with covers from formed products
alone ("source 1 … is unconditional; start there"). Measured, that skips
essentially nothing in this engine:

| cell | skipped, covers from formed products only | skipped, with witnesses |
|:--|--:|--:|
| `m 3 k 5 D 7` | 46 of 33,190 (0.14%) | 5,628 |
| `m 4 k 3 D 13` | 0 of 5,232 | 472 |
| `m 3 k 6 D 7` | 76 of 9,522 | 82 |

The reason is the schedule, not the criterion. This engine serves one stored
row at a time; a cover minted while an item is being served arrives after the
rows that could have used it were served. Upstream serves whole batches and,
by default, mints witnesses at insertion. With the witness pass
(`skip_witness 1`) the numbers are those of §2.

The pass costs one product per (inserted row × copy × block-0 variable), on
the row's **top-degree part only** and with no echelon reduction:

| cell | witness products | main products | witness wall (s) | total wall (s) |
|:--|--:|--:|--:|--:|
| `m 3 k 5 D 7` | 24,720 | 42,140 | 2.0 | 129.3 |
| `m 4 k 3 D 13` | 12,285 | 11,176 | 0.5 | 3.3 |
| `m 3 k 6 D 7` | 18 | 14,127 | 0.002 | 121.2 |

So the pass forms about as many products again as the server does, but the
expensive half of an item — the `d_λ` lifts and the echelon reductions that
the multiply-add counter measures — is only paid by the items that survive.
At `m 3 k 5 D 7` that is a **12.2% fall in multiply-adds** and a 15.3% fall in
products for 2.0 s of witness work in a 129 s run. At `m 4 k 3 D 13`, which is
small and whose profile is driven by degree falls rather than growth, the
multiply-adds fall 5.5% but the witness pass costs 0.5 s of a 3 s run, so the
wall time goes **up**. At `m 3 k 6 D 7` the pass has almost no rows it may run
on (three, by the degree bound above), forms 18 products, and changes the
outcome by six items.

## 4. Claim ceiling

Three cells, one host, one prime, one seed, single-threaded. Tier **toy**.
Nothing here says what the skip does at the four-summand `k = 5` cell, and no
extrapolation to it is made: the skippable fraction depends on how many rows
are reached by a degree-raising product of a lower-degree row, which is a
property of the instance, and the two cells measured here differ by a factor
of two in it, and the third is inert. `[pcc:unverified]`

**The default stays off.** The criterion is proved (`PROOF.md`) and the three
certified cells reproduce exactly with it on, but it is not yet worth turning
on by default: it wins clearly on one of the three cells, is neutral on one
and costs wall time on one, and the sign of the trade depends on a property of
the instance (how far the closure sits below the truncation) that is cheap to
read off a run but was measured here only three times. The honest position is
to leave `skip: false` and to turn it on per cell, after checking that the
closure has rows at degree `≤ c − 2`.

## 5. Checks

* `cd second-engine/engine && cargo test --release`: 40 pass (38 on the base,
  plus `the_skip_keeps_the_space` and `the_skip_is_inert_in_the_naive_control`).
  The first compares skip-on with skip-off on nine `(m, t, c)` cells for both
  orders of κ and with and without the witness pass — profile, `contains_one`,
  block columns, block ranks — runs the independent closedness check
  (`verify_nonzero == 0`, and insists that at least one cell actually
  exercises it), and requires the negative controls 6 and 8 to be caught by
  those same checks.
* `python3 experiments/higher-summand-growth-20261202-universal-interchange/n12-recursion/verify_native_fragment.py`
  still reports `"status": "passed"` (the frozen `src/main.rs` is untouched).

**Not done.** The independent closedness check could not be run on either
reproduction cell with the skip on. At `m 3 k 5 D 7` and `m 4 k 3 D 13` the
closure is all of `M_{≤c}` (`contains_one` is true), and the engine does not
run the check there — there is nothing for it to catch. At `m 3 k 6 D 7`,
where `contains_one` is false, `verify_closed` reconstructs a dense echelon
over all 63,004 monomial columns; it had not finished after 30 minutes and
was stopped, so it is reported as **not attempted to completion**, not as a
pass. The closedness evidence for the skip is therefore the unit-test cells
plus the equality of the profile, rank and per-block ranks at `m 3 k 6 D 7`,
which is a proper closure (rank well below the column count).

## 6. Reconciliation with PR #720, 2026-12-26

PR #720 (`second-engine/records/hky_engine_sparse_skip_20261226/`) landed on
`main` the same day as this work and, independently, gave the same engine its
own lead-cover skip. The two were reconciled onto **this** one when `main` was
merged into the branch of PRs #721/#723. What follows is what that cost.

### 6.1 Why this implementation was kept

#720's rule is `source 1` alone: covers minted from the raw projections of
formed products, read once when a queue item is served, no witness source and
no fault injection. That is a strict subset of the rule proved here — the same
source 1 (§1), plus the witness source of `PROOF.md` §2.3 and the three
negative controls 6/7/8. Keeping the subset would have dropped the only source
that actually bites on these cells (§3) and the only proof document. So the
reconciled engine runs this implementation, and #720's skip code is gone.

The subset relation is not an argument from reading the code; it is measured.
At `m 4 k 3 D 13` with `--skip on --skip-witness 0` — the engine restricted to
#720's source — the reconciled engine records **2,320 covers and skips 0
items**, which is exactly the census #720's own README §3 reports for that
cell. With the witness pass on (the default, `--skip-witness 1`) the same cell
skips 90 items.

### 6.2 What was dropped, and why

* **`SymmOptions::skip_order_desc: bool`** (#720). It is this branch's
  `skip_order: u8` under another name: #720's `true` is `skip_order == 1`
  (κ decreasing in the block-0 variable index), its `false` is
  `skip_order == 0`. Two fields for one knob would have been two ways to
  spell the same run. The driver flag `--skip-order` now accepts both
  spellings — `desc`/`asc` from #720 and `1`/`0` from here — and they were
  checked to agree run for run (`desc` ≡ `1`: 12,102 products, 90 skipped;
  `asc` ≡ `0`: 10,493 products, 799 skipped, at `m 4 k 3 D 13`).
  `--skip-order-desc` is gone; nothing else took a flag away.
* **`SymmClosure::served_items`** (#720). It is identically
  `queued_items - skipped_items`, both of which this engine already counts,
  so it was a third name for a difference of two. #720's test and the driver
  now derive it; the driver still prints a `served=` field with the same
  meaning.

**Kept from #720 in full:** the hybrid sparse/dense row store (`RowStore`,
`SymmOptions::store`, `Ech::new`/`new_dense`/`new_sparse`), the counters
`sparse_rows`, `dense_rows` and `row_bytes`, the source-1 census counters
`covers_set` and `cover_falls`, and the test `skip_reproduces_full_closure`
(mapped onto `skip_order` and the derived `served`).

`covers_set` counts source 1 only. With the witness pass on it reads **0** on
all three cells, because the witness covers are minted at the batch boundary
before the batch's own products are projected and are never higher, so source
1 has nothing left to lower. That is a fact about the two sources' relative
timing, not a dead counter: `--skip-witness 0` restores #720's census (§6.1).

### 6.3 A counter #720 changed, and that was changed back

#720 rewrote `Ech::reduce` so that the dense branch counts `nnz` multiply-adds
instead of the width of the slice `axpy_dense` actually touches. That made
`muladds` independent of the row store, which is what #720's README §3 reports
("`muladds` unchanged to the digit" across the three stores), but it is not
the work done — `axpy_dense` runs over the whole stored slice, zeros included
— and it broke the regression anchor that `RowStore::Dense` exists to
reproduce. Measured three ways at `m 3 k 5 D 7`, `--skip off`, serial:

| build | `muladds` |
|:--|--:|
| pre-2026-12-26 engine (`0002a4a4`) | 316,476,730,066 |
| `origin/main` at `5060fecc`, `--store dense` | 222,376,464,101 |
| this branch after the merge, `--store dense --parreduce off` | 316,476,730,066 |

The dense branch now counts the slice again. `muladds` therefore depends on
the row store, which is what `SymmOptions::store`'s own doc comment says it
may do. The consequence for #720's recorded numbers is written up there
(§3.1 of that record); no number in either record was edited.

### 6.4 The three certified cells after the merge

`--p 2013265921 --seed 0 --engine symm`, defaults otherwise (`--batch 64`,
`--parreduce on`, `--skip-witness 1`). Profile, rank, `contains_one` and
`block_rank` are the certified values in all **36** runs
(3 cells × {hybrid, dense} × {skip off, on} × {1, 2, 4} threads), and **every
counter is identical at 1, 2 and 4 threads** in all 12 configurations — zero
mismatches. Naive control `--engine symmnaive --m 4 --k 3 --D 13` still
collapses to rank 330, `block_rank [330, 0, 0, 0, 0]`.

| cell | store | skip | products | muladds | skipped / queued | `row_bytes` | sparse/dense rows |
|:--|:--|:--|--:|--:|--:|--:|--:|
| `m 3 k 5 D 7` | hybrid | off | 49,745 | 268,031,757,566 | 0 / 33,190 | 79,834,164 | 1,478 / 9,450 |
| `m 3 k 5 D 7` | hybrid | on | 42,266 | 233,569,242,993 | 5,535 / 33,190 | 79,831,320 | 1,478 / 9,450 |
| `m 3 k 5 D 7` | dense | off | 49,745 | 317,222,365,060 | 0 / 33,190 | 89,575,260 | 0 / 10,928 |
| `m 3 k 5 D 7` | dense | on | 42,266 | 278,589,141,412 | 5,535 / 33,190 | 89,572,416 | 0 / 10,928 |
| `m 3 k 6 D 7` | hybrid | off | 14,250 | 76,560,185,982 | 0 / 9,522 | 357,110,164 | 6,842 / 6,467 |
| `m 3 k 6 D 7` | hybrid | on | 14,127 | 76,367,216,702 | 82 / 9,522 | 357,026,404 | 6,846 / 6,463 |
| `m 3 k 6 D 7` | dense | off | 14,250 | 191,642,933,476 | 0 / 9,522 | 525,018,712 | 0 / 13,309 |
| `m 3 k 6 D 7` | dense | on | 14,127 | 190,825,698,639 | 82 / 9,522 | 525,018,272 | 0 / 13,309 |
| `m 4 k 3 D 13` | hybrid | off | 12,288 | 1,248,207,726 | 0 / 5,232 | 1,536,448 | 0 / 1,744 |
| `m 4 k 3 D 13` | hybrid | on | 12,102 | 1,236,108,736 | 90 / 5,232 | 1,536,448 | 0 / 1,744 |
| `m 4 k 3 D 13` | dense | off | 12,288 | 1,248,207,726 | 0 / 5,232 | 1,536,448 | 0 / 1,744 |
| `m 4 k 3 D 13` | dense | on | 12,102 | 1,236,108,736 | 90 / 5,232 | 1,536,448 | 0 / 1,744 |

`m 4 k 3 D 13` has no row below half density, so the hybrid store picks dense
for all 1,744 rows and the two stores agree to the digit there.

### 6.5 What §2's table now needs to reproduce

§2 was measured before the round scheme (PR #723) and before the row store
existed, so its figures are the serial, dense-store ones: they reproduce with
`--store dense --parreduce off --threads 1`, not with today's defaults. The
skip-off anchor `products 49,745 / inserted 10,928 / muladds 316,476,730,066 /
row_words 22,393,104 / row_nnz 15,527,548` was re-run that way after the merge
and is exact. Under the defaults the same cell reads the §6.4 row instead.
No number in §2 was changed.

### 6.6 What this does not do

Nothing here is a new measurement of the skip's value; §2 to §4 stand as
written. This section records only that two independent implementations of the
same criterion met, that the weaker one was removed, and what its removal cost
in API surface and in counters. The claim ceiling of §4 is unchanged.
