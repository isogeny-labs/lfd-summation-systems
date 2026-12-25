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
