# Sparse rows and the lead-cover skip on the isotypic engine — measured

Date 2026-12-26. Engine `src/cryptanalysis/hky_fp_tower_symm.rs`
(`closure_symm`) and the shared echelon in
`src/cryptanalysis/hky_fp_tower_sym3.rs`. This implements the two levers that
`records/hky_engine_sym4_20261220/README.md` §7 audits and explicitly leaves
unwritten (`[pcc:unverified]`, "an argument and a code audit, not a
measurement"), and measures them.

Every number here is `[pcc:unverified]` (an instrument note); no Otto decision
is issued from this record and it approves no upstream contract. The host is a
shared 4-vCPU container; the runs below were taken **sequentially**, not
alongside each other, but the host is contended and repeat timings of the same
configuration varied by about 6 % (the `dense` cell was 190.9 s in one run and
202.6 s in another). Treat differences under 10 % as noise.

All runs `--p 2013265921 --seed 0`, driver
`experiments/msum-growth/rust/src/bin/msum_sym_repro.rs`, single-threaded.

## 1. What was implemented

**Hybrid rows.** `ERow.data` was `Vec<u32>`, dense from the lead. It is now
upstream's `RowS` (`hky_fp_tower_fast.rs`), the same hybrid representation the
production engine uses, with upstream's own density rule (dense when
`nnz · 3 > span`). `Ech::reduce` gained a scatter-subtract branch for sparse
pivots; the two lift sites (`row_copies` in both modules) moved to a shared
`entries()` helper. §7.1's audit was accurate: four call sites, two of which
already iterated non-zeros, and nothing in the isotypic design needed a row
dense.

Two further stores are selectable so a run can be compared against the
representation earlier numbers were taken with: `RowStore::Dense` is the
pre-2026-12-26 store, and `RowStore::Sparse` is every row sparse.

**The lead-cover skip, source 1.** `PROOF.md`'s criterion with §7.2's two
substitutions: `cover` is indexed by `(λ, multiplicity column)` instead of
`(ε, column)`, and `σ` is replaced by the whole of `S_m`. Covers come only
from formed products (source 1); the witness spaces of `PROOF.md` §2.3 are
not implemented, as §7.3 advised. The cover is read once when an item is
served; since covers are only ever lowered, a skip taken on that value still
holds against the final one. Default off, as upstream's is.

## 2. A correction before the numbers: `words` is not what a row costs

§6.4 and §7.1 compared `row_words`, and read the `m3 k6 D7` ratio
`nnz/words = 0.357` as what a sparse path would buy (quoted there as
"**2.80×**"). That factor is not available, because a sparse entry is a
`(u32, u32)` pair and costs **8 bytes** against a dense word's **4**. A sparse
row is smaller than a dense one only below **half** density, and `0.357` is
only a little below it. This record therefore reports `row_bytes`, which is
what the rows actually occupy.

## 3. `m3 k6 D7`, the only proper closure in reach

`N = 63,004`; `block_cols = [11114, 20994, 9902]`; rank 19,958; `1 ∉ V`.
This is the cell type that matters: a proper closure, not a saturated one.

| store | skip | `row_words` | `row_bytes` | peak RSS | wall | `muladds` |
|:--|:--|--:|--:|--:|--:|--:|
| dense (old) | off | 131,255,023 | 500.7 MiB | 547 MB | 202.6 s | 45,461,646,972 |
| **hybrid** | off | 76,469,834 | **335.8 MiB** | **419 MB** | **124.2 s** | 45,461,646,972 |
| sparse | off | 46,905,256 | 357.9 MiB | 552 MB | 117.7 s | 45,461,646,972 |
| hybrid | **on** | 76,467,289 | 335.8 MiB | 419 MB | 114.6 s | 45,416,855,039 |

Every row of that table reports the same closure:
`profile = [0, 0, 0, 0, 0, 3, 2375, 19958]`, `rank = 19958`,
`contains_one = false`, `block_rank = [3635, 6649, 3025]`, and
`verify_nonzero = 0` from the runtime closedness check (non-vacuous here,
since `1 ∉ V`). The profile and the block ranks are exactly the values
`records/hky_engine_sym4_20261220/README.md` §6.2 recorded, and the profile
is `fast2`'s, measured again here at 202.9 s wall.

Three things to read off it.

- **The hybrid store is the best of the three, and all-sparse is not the
  floor.** In bytes the hybrid is `0.671×` the old store and all-sparse is
  `0.715×`: pure sparsity *loses* to the hybrid, because the rows that are
  denser than half pay 8 bytes an entry. The `row_words` column, which is
  what §6.4 measured, ranks them the other way round.
- **Wall time fell `×0.61` with `muladds` unchanged to the digit.** The three
  no-skip runs do identical arithmetic — same products, same insertions, same
  45,461,646,972 multiply-adds — so the 78-second difference is memory
  traffic and nothing else. Peak RSS fell `×0.77`.
- **The skip buys almost nothing.** 76 items dropped of 9,522 served
  (**0.8 %**), 114 products of 14,250, and `muladds` down 0.1 %. The 124.2 s →
  114.6 s difference is inside the host's noise. This is a real but negligible
  effect, not a speedup.

`m4 k3 D13` (saturated, `1 ∈ V`) agrees across all three stores and with
`fast2` on the full profile, and the skip drops **0** items there against
2,320 covers recorded.

### 3.1 Note added 2026-12-26 after the reconciliation with PRs #721/#723

PR #720 was merged with the branch of PRs #721/#723, which had given the same
engine a batched parallel closure loop, a parallel in-block echelon reduction
(`--parreduce`, **on by default**) and its own, stronger lead-cover skip. Two
things in §3 above therefore no longer reproduce from the command line in §7
as it stands. Nothing above was edited; this note says what changed.

**1. The `muladds` column.** #720 also changed `Ech::reduce` so that the dense
branch counted `nnz` rather than the width of the slice `axpy_dense` actually
runs over. That is what made the three stores report the same
45,461,646,972 and licensed the reading "the three no-skip runs do identical
arithmetic". The reconciliation changed it back, because `axpy_dense` does
touch the whole slice, zeros included, and because the `nnz` count broke the
pre-2026-12-26 regression anchor that `RowStore::Dense` exists to reproduce
(`m 3 k 5 D 7`, serial, `--skip off`: 316,476,730,066 before #720,
222,376,464,101 on #720, 316,476,730,066 again after the merge). `muladds` is
now the work done, so it depends on the store.

Re-measured after the merge, `--store <s> --parreduce off --skip off
--threads 1`, i.e. #720's own schedule:

| store | `row_words` | `row_bytes` | `muladds` (now) | `muladds` (as §3 reports it) |
|:--|--:|--:|--:|--:|
| dense (old) | 131,255,023 | 525,020,092 (500.7 MiB) | 187,592,706,301 | 45,461,646,972 |
| hybrid | 76,469,834 | 352,087,752 (335.8 MiB) | 73,364,975,540 | 45,461,646,972 |
| sparse | 46,905,256 | 375,242,048 (357.9 MiB) | 45,461,646,972 | 45,461,646,972 |

Every `row_words` and `row_bytes` figure in §3 reproduces **exactly**; so do
`products = 14,250`, `inserted = 13,309`, the profile, the rank and the block
ranks. §3's single `muladds` value is the all-sparse one, which is the true
non-zero count — the quantity §6's "this round does not change the arithmetic
at all" was really about. That conclusion stands: the stores still perform the
same multiplications on the same non-zeros; what the restored counter now also
charges the dense rows for is the zeros their slices carry. The `×0.61` wall
figure and the RSS figures are unaffected (they were never counts).

**2. The default schedule.** `--parreduce` now defaults to **on**, and the
round scheme moves the cost counters and the stored rows (not the space). To
reproduce §3 as measured, pass `--parreduce off --threads 1` alongside
`--store`. Under the defaults the same cell reads the table in
`second-engine/records/hky_engine_symm_skip_20261226/README.md` §6.4.

**3. The skip.** `--skip on` now runs the proved rule of
`hky_engine_symm_skip_20261226/PROOF.md`, which is #720's source 1 **plus** a
witness source and three fault injections. `--skip-witness 0` restricts it to
#720's source 1; that configuration reproduces §3's census for `m4 k3 D13`
exactly (2,320 covers, 0 items dropped). §4's conclusion — that source 1 alone
does almost nothing on these cells — is reproduced, not overturned: it is what
motivated the witness source. `--skip-order-desc` is gone; `--skip-order`
takes `desc`/`asc` (and `1`/`0`) and means the same thing.

## 4. Why source 1 alone does so little, and what would not fix it

A cover is recorded at the lead of a *formed projection*. A row enters the
echelon at the lead its *reduction* produced, which is the projection's lead
only when that column was still free. Once the low columns are pivots — which
is most of a closure — the two part company, and a served row's lead is
usually a column no product ever led at. 4,787 covers were recorded at
`m3 k6 D7` and only 76 items were skipped.

The tempting repair — record the cover at the reduced row's lead — is
**unsound** and was not made. (W) asks for `w = Σ λ_i π T_{a_i} s_i` with
`lead(w) = ℓ`; the reduced row is `w` minus a combination of stored rows,
which carry no bound on `κ`, so it is not of that form.

That leaves the witness spaces of `PROOF.md` §2.3, which is where upstream
gets its covers, and which §7.3 already flagged as the part whose economics
are untested here: a witness needs the top-degree part of `π_λ T_a s` for
every representative `a`, i.e. exactly the lift and product the skip exists to
avoid, and a lift here costs `d_λ` copies. Nothing in this record says whether
that pays. It remains unimplemented and unmeasured.

## 5. What this does to the memory projection — less than it looks

§6.5 projects **≈ 164 GB** for `m4 k5 D13` from `Σ_λ col² · 4 B` over the
multiplicity blocks. That model can now be checked against a measurement for
the first time. At `m3 k6 D7`, `Σ col² · 4 B = 2.649 GB` against a measured
dense store of **500.7 MiB**: the model overstates this engine's row memory by
a factor **5.0** at this cell, because the echelon holds 13,309 rows against
42,010 block columns and the rows are trimmed.

So the `164 GB` figure is not this engine's memory, and the `×0.671` measured
here must not simply be applied to it either: both corrections depend on the
rank-to-columns ratio and on row density, and `m4 k5 D13` is a different cell
whose closure may be far nearer saturation. **No revised figure for
`m4 k5 D13` is offered.** The honest statement is that the one projection in
hand rests on a model that is loose by 5× where it can be checked, in the
conservative direction, and that a figure for the four-summand cell needs a
measurement at or near that size, which nobody has made.

## 6. Compute is still the binding constraint

PR #718 measured the isotypic engine at 0.44× the memory and 5.9× the
arithmetic of the production split engine. This round does not change the
arithmetic at all: `muladds` is identical with the hybrid store, and the skip
removes 0.1 % of it. What it changes is how fast that arithmetic runs —
`×0.61` wall at `m3 k6 D7` — and how much the rows cost.

For reference, `fast2` closed this cell in 202.9 s wall and 1,287 MB peak RSS
against the isotypic engine's now 124.2 s and 419 MB, both single-run on the
same contended host. That is the first cell where the isotypic engine is
faster than the production engine as well as smaller, but it is one small
proper closure and nothing is claimed from it beyond the instance: the
four-summand cells `m4 k4 D13` and `m4 k5 D13` were not run, and §6.6's
negative result there stands.

The levers §7.3 lists that remain untouched are `fp_gemm` batching, epochs,
interreduction, the sweep, and **parallelism** — the engine is still
single-threaded on a 4-vCPU host.

## 7. How to reproduce

```sh
cd second-engine/engine && cargo test --release          # 39 tests
cd experiments/msum-growth/rust && cargo build --release
./target/release/msum_sym_repro --m 3 --k 6 --p 2013265921 --seed 0 --D 7 \
    --engine symm --store hybrid --verify on
```

`--store hybrid|dense|sparse`, `--skip on|off`, `--skip-order desc|asc`.
`--store dense` reproduces the pre-2026-12-26 store: it returns
`row_words = 131,255,023` and `row_nnz = 46,905,256` at this cell, which are
§6.4's recorded figures to the digit, and that is the check that the
comparison baseline here is the engine the earlier census measured.

The new test `skip_reproduces_full_closure` requires the skipped run to agree
with the unskipped one in profile, `contains_one` and per-block ranks, in both
`κ` orders, and requires it to both serve and skip at least one item, so it
cannot pass vacuously. The four test cells of the earlier record are too small
to skip anything; three larger cells were added for that reason.
