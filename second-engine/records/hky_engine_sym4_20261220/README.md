# `S_4` isotypic closure — what was built, and the measured column census

Date 2026-12-20. Engine `src/cryptanalysis/hky_fp_tower_symm.rs`
(`closure_symm`), the generic `S_m` form of the frozen `S_3` prototype
`hky_fp_tower_sym3.rs`. The mathematics is `SYMMETRY.md` in
`records/hky_engine_sym3_20261219/`; §2.2 of that file is the `S_4` case
implemented here.

Every number here is `[pcc:unverified]` (an instrument note); no Otto
decision is issued from this record and it approves no upstream contract.

**Status: partial.** The engine exists and is validated on small cells by
`cargo test --release` (36 tests pass). It has **no driver flag yet**, so no
paper-sized four-summand cell has been closed with it. The column census
below is exact but is a combinatorial count, not an observation of the
engine on a paper cell. Read §3 before quoting any memory figure.

## 1. What the engine does

`V = V_{F,c}` is an `F_p[S_m]`-submodule of `M_{≤c}`. Only the multiplicity
spaces `U_λ = e_{T1,T1} V` are stored, one echelon each; the `d_λ` copies
`e_{T,T1} U_λ` are reconstructed through the group action. Primitive
idempotents come from the Gelfand–Tsetlin / Young–Jucys–Murphy construction
(`e_T` = joint eigenprojector of `X_k = Σ_{i<k} (i k)` at the content vector
of a standard Young tableau `T`), so the basis is adapted to the whole chain
`S_1 ⊂ … ⊂ S_m`; the chain's last point is **ring block 0**, so the chain's
`S_{m−1}` is exactly `H = Stab(block 0)` and the `H`-type of a stored row is
the shape of `T` with its largest entry removed.

`S_4 ↓ S_3` is multiplicity-free, as `SYMMETRY.md §2.2` says, so `T1(λ)` is
well defined for all five irreps. **No obstruction was found**: the run-time
asserts (idempotency, pairwise orthogonality, `Σ_T e_T = 1`,
`e_{T1,T} e_{T,T1} = e_{T1,T1}`, `e_{T,T1} e_{T1,T} = e_{T,T}`) all hold at
`m = 4`, and the orbit lift/project round trip is the identity.

**Exactness** needs `p ∤ m!` (semisimplicity of `F_p[S_m]`); `closure_symm`
asserts it and names the failure.

## 2. Exact column census (`column_census.py`)

`mult_λ = (1/|G|) Σ_g χ_λ(g) · Fix(g)`, with `Fix(g)` the number of
square-free masks of degree `≤ D` constant on the cycles of `g`; the
involution split's parts are `(N ± Fix(τ))/2`. No engine run is needed.

The method reproduces the two recorded `S_3` numbers exactly, which is what
makes it trustworthy:

| cell | `block_cols` | recorded by `sym3` |
|:--|:--|:--|
| `m3 k5 D7` | `2992, 5456, 2480` | `2992, 5456, 2480` ✓ |
| `m3 k5 D7` split | `8448, 7936` | `8448, 7936` ✓ |

Four-summand cells, `Σ(block cols)²` against the production 2-part split:

| cell | `N` | `block_cols` `(4),(3,1),(2,2),(2,1,1),(1⁴)` | split `part_cols` | isotypic `Σcol²` | split `Σcol²` | ratio | model `2/\|G\|` |
|:--|--:|:--|:--|--:|--:|--:|--:|
| `m4 k3 D13` | 4,096 | 330, 630, 336, 378, 70 | 2304, 1792 | 766,480 | 8,519,680 | **0.0900** | 0.0833 |
| `m4 k4 D12` | 64,839 | 3807, 9062, 5386, 7086, 1816 | 34403, 30436 | 179,131,341 | 2,109,916,505 | **0.0849** | 0.0833 |
| `m4 k4 D13` | 65,399 | 3855, 9154, 5430, 7134, 1820 | 34727, 30672 | 182,347,997 | 2,146,736,113 | **0.0849** | 0.0833 |
| `m4 k5 D13` | 988,116 | 48923, 130757, 82271, 116060, 34200 | 508768, 479348 | 40,898,934,019 | 488,619,382,928 | **0.0837** | 0.0833 |

`Σ_λ d_λ · mult_λ = N` on every row (the `(dim)` identity of `SYMMETRY.md`).
The ratio approaches `1/12` from above as the cell grows, exactly as the
`S_3` ratio `0.334` approaches `1/3`.

## 3. What that does and does not say about memory

The `×1/12` is a ratio between two **dense-style** models (`Σ block²`). The
production engine is sparse with skipping: its projected 505 GB for
`m4 k5 D13` is `0.26 ×` the dense-style split (1.95 TB at 4 B/entry). The
prototype here stores echelon rows **densely from the lead**, with no sparse
or skip path, so it does not inherit that `0.26`:

| store | `Σcol²` at `m4 k5 D13` | at 4 B/entry |
|:--|--:|--:|
| full dense | 976,373,229,456 | 3.91 TB |
| 2-part split, dense-style | 488,619,382,928 | 1.95 TB |
| 2-part split, production (sparse+skip) | — | ~505 GB (projected elsewhere) |
| **isotypic multiplicity-only, dense rows (this engine)** | 40,898,934,019 | **~164 GB** |
| isotypic + the same sparsity as production | — | ~42 GB |

So the honest projection for the engine **as it stands** is ~164 GB, not
42 GB; 42 GB assumes a sparse path that is not implemented. 164 GB is still
under the 256 GB ceiling, which is the actionable point: the model brings the
cell inside the ceiling even without sparsity.

## 4. Compute, which is now the binding constraint

This is a memory construction, not a speed one. Each stored row is lifted and
multiplied `d_λ` times (the copies are not related by one group element), a
copy factor of `N / Σ_λ mult_λ = 988,116 / 412,211 = 2.40` at `m4 k5 D13`.
Each product then fans out to every `(λ', T')` of the same `H`-type: 2, 14,
12, 14, 2 echelon reductions per stored row and variable for the five irreps.

Order-of-magnitude extrapolation from the one timing in hand (`m3 k5 D7`,
155 s single-threaded, 163,840 reductions against echelons ≤ 5,456 wide):
`m4 k5 D13` needs ≈ 23 M reductions against echelons up to 130,757 wide, so
**tens of hours single-threaded at best**. Treat that as an estimate, not a
measurement — nothing at that size was run. No sparse path, no skipping, no
interreduction, no parallelism is implemented.

## 5. How to reproduce

```sh
python3 second-engine/records/hky_engine_sym4_20261220/column_census.py
cd second-engine/engine && cargo test --release   # 36 tests
```

The engine itself has no driver flag yet; the remaining step is `--engine
symm` in `experiments/msum-growth/rust/src/bin/msum_direct_opt.rs`
(`src/main.rs` there is frozen byte-for-byte by another custody record and
must not be touched).

---

## 6. Port to the refreshed engine extract (2026-12-25)

`second-engine/engine` was refreshed from crypto `7014d5dd2a` (November) to
`d6b9ed2753a6c2c62b525c3b5c0363703d9cce73`, with `hky_fp_tower_sym3.rs` and
`hky_fp_tower_symm.rs` deliberately left out because they were written against
the old file. They are back on the refreshed extract. What the port needed:

- **one line of the engine files.** Upstream exposes the chain normal form as
  `hky_fp_tower_fast::mul_tower_var_pub`, `pub(super)` but behind
  `#[cfg(test)]`; the gate is dropped and the symmetry modules import it as
  `mul_tower_var_pub as mul_tower_var`. (The November extract had widened the
  private `mul_tower_var` itself — a larger edit.) Nothing else in the four
  refreshed engine files or in `fp_gemm.rs` changed, and neither symmetry
  module reaches into anything upstream rewrote.
- **two rows of `cryptanalysis/mod.rs`**, and the two module files themselves,
  unchanged apart from that import.
- The `pub(in crate::cryptanalysis)` helpers and echelon types still live in
  `hky_fp_tower_sym3.rs` and are used, not duplicated, by the `S_m` module.
- `hky_fp_tower_symm.rs` gained two read-only output fields, `row_words` and
  `row_nnz` (§6.4). They are computed after the run and change no arithmetic.

### 6.1 Tests

`cargo test --release` in `second-engine/engine`: **32 passed, 0 failed**.
23 are the refreshed extract's baseline; **9 are new to this worktree** —
4 from `hky_fp_tower_sym3` (`idempotents_are_matrix_units`,
`lift_project_roundtrip`, `matches_fast2_small`, `verify_detects_non_closure`)
and 5 from `hky_fp_tower_symm` (`agrees_with_sym3_prototype`,
`lift_project_roundtrip`, `matches_fast2_small`, `naive_control_collapses`,
`s3_and_s4_decompositions_exist`). The 2026-12-20 record claims 36; the
difference is the 16-bit coefficient path (`hky_coef.rs`), which is not part of
this port and is being brought over separately.

### 6.2 Reproduction of the recorded `S_3` cells

Driver: `experiments/msum-growth/rust/src/bin/msum_sym_repro.rs`, new here.
`src/main.rs` is frozen byte-for-byte by the n12-recursion custody record and
`src/bin/msum_direct_opt.rs` (which carries `--engine sym3`) was under repair
in another worktree, so neither could be touched; the new binary copies the
instance construction from `src/main.rs` verbatim, so the generator is
identical. All runs `--p 2013265921 --seed 0`, 4 shared vCPU.

| cell | engine | profile `dims[0..=D]` | rank | `1∈V` | block ranks |
|:--|:--|:--|--:|:--:|:--|
| `m3 k5 D7` | `fast2` split | `1 16 121 576 1941 4944 9949 16384` | 16384 | yes | `part_cols [8448, 7936]` |
| `m3 k5 D7` | `sym3` | `1 16 121 576 1941 4944 9949 16384` | 16384 | yes | `2992, 5456, 2480` |
| `m3 k5 D7` | `symm` (`m=3`) | `1 16 121 576 1941 4944 9949 16384` | 16384 | yes | `2992, 5456, 2480` |
| `m3 k6 D7` | `sym3` | `0 0 0 0 0 3 2375 19958` | 19958 | no | `3635, 6649, 3025` |
| `m3 k6 D7` | `symm` (`m=3`) | `0 0 0 0 0 3 2375 19958` | 19958 | no | `3635, 6649, 3025` |

`2992 + 2·5456 + 2480 = 16384` and `3635 + 2·6649 + 3025 = 19958`: the `(dim)`
identity of `SYMMETRY.md`. Every recorded number reproduces exactly, and the
generic `S_m` engine agrees with the frozen `S_3` prototype on the production
cells, not only on the test cells. Times: `sym3` 224 s and 185 s, `symm`
322 s and 207 s, `fast2` 19 s.

### 6.3 Four summands against the definitional engine

`m = 4, k = 3` (`deg g = 12`, so `D ≥ 12` is where anything happens):

| cell | engine | rank | `1∈V` | blocks |
|:--|:--|--:|:--:|:--|
| `m4 k3 D12` | `fast2` split | 1 | no | `part_cols [2304, 1792]` |
| `m4 k3 D12` | `symm` | 1 | no | `1, 0, 0, 0, 0` |
| `m4 k3 D13` | `fast2` split | 4096 | yes | `part_cols [2304, 1792]` |
| `m4 k3 D13` | **`symm`** | **4096** | **yes** | `330, 630, 336, 378, 70` |
| `m4 k3 D13` | `symmnaive` (control) | **330** | yes | `330, 0, 0, 0, 0` |

Profiles agree degree by degree with `fast2`
(`1 13 79 299 794 1586 2510 3302 3797 4017 4083 4095 4096 4096`).
`330 + 3·630 + 2·336 + 3·378 + 70 = 4096` ✓, and `block_cols` are exactly the
census row for `m4 k3 D13`. The naive control reaches 330 against the true
4096 — it recovers only the trivial component and stops, as `SYMMETRY.md §3`
predicts.

`m4 k4 D13` (`N = 65,399`) was attempted and **did not finish**: see §6.6.
That is an instrument limit, not a result about the engine's correctness.

### 6.4 Measured row density (new)

`row_words = Σ row.data.len()` is what the dense-from-lead echelon rows
occupy; `row_nnz` is what a sparse row representation would occupy.

| cell | rank | `row_words` | `row_nnz` | `nnz/words` | peak RSS |
|:--|--:|--:|--:|--:|--:|
| `m4 k3 D13` (saturated, `1∈V`) | 4096 | 384,112 | 384,112 | **1.000** | — |
| `m3 k5 D7` (saturated, `1∈V`) | 16384 | 22,393,104 | 15,527,548 | **0.693** | 98 MB |
| `m3 k6 D7` (proper, `1∉V`) | 19958 | 131,255,023 | 46,905,256 | **0.357** | 571 MB |

Dense-from-lead rows are therefore between 1.0× and 2.8× larger than their
non-zeros, and the gap grows with the cell. On the cells that matter — proper
closures, where `1 ∉ V` — the stored rows are already two-thirds zeros.

### 6.5 The memory projection stands at ~164 GB

Nothing here changes §3. The `m4 k5 D13` figure for this engine **as it stands**
is **≈ 164 GB** (`Σ col² · 4 B` over the multiplicity blocks), not 42 GB: 42 GB
assumes a sparse path that is not implemented. §6.4 is the first measurement of
what that path would actually buy on this engine's own rows (a factor 1.0–2.8,
not the 3.9 that `164/42` implies), so the 42 GB figure remains a projection of
a projection and must not be quoted as this engine's memory.

### 6.6 `m4 k4 D13` did not finish (negative result)

The largest four-summand cell attempted here, `m4 k4 D13` (`N = 65,399`), was
run with both engines on the shared 4-vCPU host against a 90-minute cap:

| engine | outcome | wall | peak RSS |
|:--|:--|--:|--:|
| `fast2` split (rayon, 4 threads) | finished, rank 65,399, `1∈V`, `part_cols [34727, 30672]`, profile `1 17 137 697 2517 6885 14893 26333 39203 50643 58651 63019 64839 65399` | 3,303 s | 2.69 GB |
| `symm` (single-threaded) | **killed at the 5,400 s cap, incomplete** | > 5,400 s | 0.37 GB at the kill |

So the four-summand agreement check stands at `m4 k3 D13` (§6.3) and at the
`cargo test` cells, not at `m4 k4 D13`. Two things must **not** be read off the
table above. The memory column is not a ratio: `symm` was still inserting rows
when it was killed, so 0.37 GB is a lower bound on its peak, and the only sound
statement is that it had not yet reached a seventh of the split engine's peak.
The time column compares a single-threaded engine with a four-threaded one on a
contended host; `symm` ran about half the run alongside `fast2`.

What the table does establish, and it is the point §4 was making, is that
**compute is the binding constraint**: the isotypic engine could not close, in
90 minutes, a cell the production engine closes in 55, even though its stored
space is an order of magnitude smaller. The engine is exact and agrees with the
definitional engine wherever both finish; it is simply too slow, for the
reasons §7 sets out — no skip, no sparsity, no interreduction, no parallelism.

## 7. Can the isotypic engine take a sparse row path and the lead-cover skip?

The question the port was meant to answer. §4 said compute, not memory, is now
the binding constraint, and the refreshed upstream engine has two things this
engine does not use at all: a hybrid sparse/dense row representation
(`hky_fp_tower_fast::RowS`) and the lead-cover skip criterion
(`records/hky_engine_skip_20261118/PROOF.md`). Short answer: **the dense-row
design is not load-bearing, and the skip criterion transfers with its proof.
Neither is implemented here; what follows is an argument and a code audit, not
a measurement.** `[pcc:unverified]`

### 7.1 Sparse rows: not load-bearing, four call sites

`ERow.data` (`hky_fp_tower_sym3.rs`, `pub(in crate::cryptanalysis)`, shared by
both modules) is `Vec<u32>`, dense from the lead with trailing zeros trimmed.
It is read in exactly four places:

| site | what it does | sparse-ready? |
|:--|:--|:--|
| `Ech::reduce` (`sym3.rs:665`) | `axpy_dense` of the pivot row into a dense accumulator | needs a sparse branch |
| `Ech::insert` (`sym3.rs:677`) | stores the row the reduction produced | needs the hybrid choice |
| `row_copies` (`symm.rs:825`) | lifts a stored row to its `d_λ` `M`-copies | **already iterates non-zeros only** (`.filter(|(_, &x)| x != 0)`) |
| `verify_closed` (`symm.rs:1037`) | the same lift | same |

Everything downstream of `row_copies` is **already sparse**: the lift emits a
`Vec<(u32, u32)>`, the product step scatters into `Buf` with a touched-list (so
clearing costs what was touched, not `|M|`), `Buf::bucketise` walks only the
touched columns, and `project` walks only non-empty orbit buckets. The dense
accumulator in `reduce` is one vector of `max_λ mult_λ` `u64` — 1.0 MB at
`m4 k5 D13`, which is not the problem; the problem is the `Σ col²`-shaped row
store.

So the change is: replace `ERow.data: Vec<u32>` with upstream's
`RowS { Sparse(Vec<(u32,u32)>), Dense { lead, v, nnz } }` — which is already
`pub(super)` in `hky_fp_tower_fast.rs`, i.e. reachable from these modules
without any new visibility edit — give `Ech::reduce` a scatter-subtract branch
for sparse pivots, and switch the two lifts to `RowS::for_each`. No other code
in either module touches row storage. There is no place where a copy, a matrix
unit or an idempotent needs a row dense: the matrix units act on *orbit
coordinates*, orbit by orbit, and a monomial's orbit has at most `|S_m|` slots,
so a lift maps one non-zero to at most `|S_m|` non-zeros **inside its own
orbit**. Isotypic projection does not spread a row across the whole column
range; it is orbit-local.

What it buys, measured (§6.4): 1.00× on a saturated cell, 1.44× at `m3 k5 D7`,
**2.80× at `m3 k6 D7`**, the only proper closure in reach. That is the honest
range — not the 3.9× that the record's `164 GB → 42 GB` line implies, which
was borrowed from the production engine's sparse **and skipping** factor.

### 7.2 The lead-cover skip: the proof transfers, with two substitutions

`PROOF.md §3` proves `W = V` with the skip on, for the involution engine. Its
machinery is: (C) commutativity of the `T_v`, (G) `deg T_v x ≤ deg x + 1`, the
part projections `π_ε`, and (E) "the final rows of a part of degree `≤ d` are a
basis of `U_{ε,≤d}`". Transferring it needs two substitutions and nothing else.

1. **Parts become isotypic blocks.** `cover` is indexed by `(λ, multiplicity
   column)` instead of `(ε, column)`. This is well posed in the present code:
   `Space::build` sorts monomials degree-descending
   (`symm.rs:589`) and appends block columns orbit by orbit in that order, and
   `col_deg[λ]` already records each block column's degree — so a stored row's
   lead has a degree and higher degrees come first, which is all (E) uses. The
   analogue of (E) is the identity the engine already reports `dims` with:
   `U_{≤d} = ⊕_λ ⊕_i e^λ_{i1} U_{λ,≤d}`.
2. **`σ` becomes the whole of `S_m`.** The proof's two uses of `σ` both
   generalise. (a) The final step `T_{σb} U = σ T_b σ U ⊆ σ W = W` becomes
   `T_{gb} U = g T_b g^{-1} U ⊆ g W = W`, valid because `U` and `W` are
   `S_m`-submodules — which is exactly what this engine maintains by
   construction (`SYMMETRY.md §2`), and is stronger than the involution
   engine's `σ`-invariance. (b) Case 3 needs `T_b w ∈ W` for
   `w = Σ λ_i e T_{a_i} s_i` with `e ∈ F_p[S_m]` an idempotent or matrix unit.
   Writing `e = Σ_g c_g g` and using `T_b g = g T_{g^{-1}b}`:

   > `T_b e T_a s = Σ_g c_g · g · T_a · T_{g^{-1}b} s`

   `T_{g^{-1}b} s = g^{-1} T_b (g s)`, and `g s ∈ U_{≤d−1} ⊆ K` by the
   induction on `d` (`U_{≤d−1}` is `S_m`-invariant), so `T_b(g s) ∈ W` and
   `T_{g^{-1}b} s ∈ g^{-1}W = W`; by (G) it is in `U`; then `T_a` of it is in
   `W` by `H(κ₁)` (`κ(a) < κ(b)`), and `g W = W`. This is the same two-line
   computation as the involution case, with `σ` replaced by a sum over `S_m`.

3. **`κ` is defined on the `t` block-0 variables.** Fact (A) of `SYMMETRY.md`
   says those are the only variables whose products the engine forms, so they
   are exactly the proof's "representatives". The order has `t` values rather
   than `nt/2`, so the variable with `κ = 0` can never skip: the skippable
   fraction is at most `(t−1)/t`, the same shape as upstream.

Nothing in the argument needs the covering vector `w` to be dense, and nothing
needs the parts to be eigenspaces of an involution rather than isotypic blocks;
the involution is used only through `π_ε W ⊆ W` and `σ W = W`, both of which
the isotypic engine has in the stronger form `e W ⊆ W` for every `e ∈ F_p[S_m]`
and `g W = W` for every `g ∈ S_m`.

**Cost.** One `u16` per block column: `Σ_λ mult_λ = 412,211` entries ≈ 0.8 MB
at `m4 k5 D13`. Negligible against 164 GB.

**What the skip buys here, and why it is worth more than upstream.** In the
involution engine a skipped item saves one product and one reduction. Here an
item is dropped *before* the row is lifted, so it saves the whole fan-out: the
copy factor `2.40` (§4) times the 2–14 echelon reductions per copy. The skip is
applied to the stored row's lead in its own block, which is the one quantity the
engine has cheaply to hand.

### 7.3 What is genuinely harder, and what was not done

- **Witness spaces** (`PROOF.md §2.3`, `skip_witness`) carry over verbatim in
  form — a labelled semi-echelon per block and degree — but they need the
  top-degree part of `π_λ T_a s` for every representative `a`, i.e. the lift
  and the product the skip is meant to avoid. Upstream pays that at insertion
  and wins; whether it wins here, where a lift costs `d_λ` copies, is a
  measurement nobody has made. The skip works without witnesses (source 1,
  covers from formed products, is unconditional); start there.
- **The vector kernels are already available and already partly used.**
  `axpy_dense`, `detect_simd` and `Simd` are imported from
  `hky_fp_tower_fast`, so the reduction inner loop is the same AVX-512/AVX2
  kernel the production engine uses. What the isotypic engine does *not* use is
  `fp_gemm` batching, epochs, interreduction, the sweep and parallelism — all
  of which are schedule, not representation, and none of which the isotypic
  structure obstructs. The engine is single-threaded throughout; on this
  4-vCPU host that alone is a factor the port did not touch.
- **Not implemented, not measured.** No sparse rows, no skip, no witnesses, no
  parallelism were written in this port. §7.1 and §7.2 are a code audit and a
  proof sketch. The claim is that nothing in the isotypic design blocks them —
  not that they work.
